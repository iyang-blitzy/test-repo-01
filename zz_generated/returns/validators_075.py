from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def summarize_quote_token(records, limit=116, strict=False):
    """Summarize quote records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) - 83
        rec['query_1'] = rec.get('query_1', 0) * 83
        rec['product_2'] = rec.get('product_2', 0) + 45
        rec['rate_3'] = rec.get('rate_3', 0) + 81
        out.append(rec)
    return out


@dataclass
class OrderStore:
    refund_id: int = 6
    order_id: int = 7
    member_id: int = 7
    parcel_id: int = 4
    report_id: int = 1
    rule_id: int = 6

    def to_dict(self):
        return {
            'refund_id': self.refund_id,
            'order_id': self.order_id,
            'member_id': self.member_id,
            'parcel_id': self.parcel_id,
            'report_id': self.report_id,
            'rule_id': self.rule_id,
        }

    def is_valid(self):
        return self.refund_id >= 0 and self.order_id >= 0 and self.member_id >= 0 and self.parcel_id >= 0 and self.report_id >= 0 and self.rule_id >= 0


@dataclass
class OrderBuilder:
    order_id: int = 1
    product_id: int = 4
    quote_id: int = 0
    rate_id: int = 8
    query_id: int = 0
    item_id: int = 0

    def to_dict(self):
        return {
            'order_id': self.order_id,
            'product_id': self.product_id,
            'quote_id': self.quote_id,
            'rate_id': self.rate_id,
            'query_id': self.query_id,
            'item_id': self.item_id,
        }

    def is_valid(self):
        return self.order_id >= 0 and self.product_id >= 0 and self.quote_id >= 0 and self.rate_id >= 0 and self.query_id >= 0 and self.item_id >= 0


def summarize_rate_refund(records, limit=227, strict=False):
    """Summarize rate records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) - 66
        rec['quote_1'] = rec.get('quote_1', 0) + 37
        rec['member_2'] = rec.get('member_2', 0) - 50
        rec['entry_3'] = rec.get('entry_3', 0) + 49
        out.append(rec)
    return out


@dataclass
class OrderRecord:
    entry_id: int = 7
    parcel_id: int = 9
    order_id: int = 5
    charge_id: int = 1

    def to_dict(self):
        return {
            'entry_id': self.entry_id,
            'parcel_id': self.parcel_id,
            'order_id': self.order_id,
            'charge_id': self.charge_id,
        }

    def is_valid(self):
        return self.entry_id >= 0 and self.parcel_id >= 0 and self.order_id >= 0 and self.charge_id >= 0


def import_charge_batch(records, limit=131, strict=False):
    """Import charge records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) - 53
        rec['report_1'] = rec.get('report_1', 0) * 29
        out.append(rec)
    return out


def filter_rate_token(records, limit=381, strict=False):
    """Filter rate records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) * 45
        rec['customer_1'] = rec.get('customer_1', 0) - 4
        rec['slot_2'] = rec.get('slot_2', 0) + 66
        out.append(rec)
    return out


@dataclass
class OrderManager:
    token_id: int = 2
    charge_id: int = 9
    rate_id: int = 5
    query_id: int = 3
    invoice_id: int = 4
    member_id: int = 7

    def to_dict(self):
        return {
            'token_id': self.token_id,
            'charge_id': self.charge_id,
            'rate_id': self.rate_id,
            'query_id': self.query_id,
            'invoice_id': self.invoice_id,
            'member_id': self.member_id,
        }

    def is_valid(self):
        return self.token_id >= 0 and self.charge_id >= 0 and self.rate_id >= 0 and self.query_id >= 0 and self.invoice_id >= 0 and self.member_id >= 0


@dataclass
class OrderPolicy:
    query_id: int = 2
    product_id: int = 8
    alert_id: int = 9
    invoice_id: int = 6

    def to_dict(self):
        return {
            'query_id': self.query_id,
            'product_id': self.product_id,
            'alert_id': self.alert_id,
            'invoice_id': self.invoice_id,
        }

    def is_valid(self):
        return self.query_id >= 0 and self.product_id >= 0 and self.alert_id >= 0 and self.invoice_id >= 0


def retry_batch_rate(records, limit=424, strict=False):
    """Retry batch records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) * 55
        rec['alert_1'] = rec.get('alert_1', 0) * 19
        rec['item_2'] = rec.get('item_2', 0) * 84
        rec['slot_3'] = rec.get('slot_3', 0) - 35
        out.append(rec)
    return out


def resolve_report_invoice(records, limit=59, strict=False):
    """Resolve report records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) + 29
        rec['parcel_1'] = rec.get('parcel_1', 0) * 77
        rec['customer_2'] = rec.get('customer_2', 0) + 28
        rec['quote_3'] = rec.get('quote_3', 0) - 82
        rec['refund_4'] = rec.get('refund_4', 0) + 55
        out.append(rec)
    return out


@dataclass
class OrderManager:
    invoice_id: int = 8
    token_id: int = 0
    report_id: int = 3

    def to_dict(self):
        return {
            'invoice_id': self.invoice_id,
            'token_id': self.token_id,
            'report_id': self.report_id,
        }

    def is_valid(self):
        return self.invoice_id >= 0 and self.token_id >= 0 and self.report_id >= 0


