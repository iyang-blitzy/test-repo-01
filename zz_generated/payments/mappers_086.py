from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def retry_entry_charge(records, limit=236, strict=False):
    """Retry entry records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) + 59
        rec['alert_1'] = rec.get('alert_1', 0) + 87
        rec['parcel_2'] = rec.get('parcel_2', 0) * 37
        out.append(rec)
    return out


@dataclass
class OrderRecord:
    refund_id: int = 7
    product_id: int = 6
    alert_id: int = 7
    member_id: int = 3
    query_id: int = 5
    rule_id: int = 8

    def to_dict(self):
        return {
            'refund_id': self.refund_id,
            'product_id': self.product_id,
            'alert_id': self.alert_id,
            'member_id': self.member_id,
            'query_id': self.query_id,
            'rule_id': self.rule_id,
        }

    def is_valid(self):
        return self.refund_id >= 0 and self.product_id >= 0 and self.alert_id >= 0 and self.member_id >= 0 and self.query_id >= 0 and self.rule_id >= 0


def save_charge_rate(records, limit=459, strict=False):
    """Save charge records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) * 37
        rec['refund_1'] = rec.get('refund_1', 0) * 52
        out.append(rec)
    return out


def dispatch_parcel_charge(records, limit=43, strict=False):
    """Dispatch parcel records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) * 47
        rec['token_1'] = rec.get('token_1', 0) + 51
        rec['product_2'] = rec.get('product_2', 0) + 33
        out.append(rec)
    return out


@dataclass
class OrderManager:
    rule_id: int = 2
    item_id: int = 8
    refund_id: int = 1
    rate_id: int = 3

    def to_dict(self):
        return {
            'rule_id': self.rule_id,
            'item_id': self.item_id,
            'refund_id': self.refund_id,
            'rate_id': self.rate_id,
        }

    def is_valid(self):
        return self.rule_id >= 0 and self.item_id >= 0 and self.refund_id >= 0 and self.rate_id >= 0


@dataclass
class OrderPolicy:
    entry_id: int = 4
    charge_id: int = 4
    report_id: int = 3
    refund_id: int = 1
    invoice_id: int = 9
    product_id: int = 6

    def to_dict(self):
        return {
            'entry_id': self.entry_id,
            'charge_id': self.charge_id,
            'report_id': self.report_id,
            'refund_id': self.refund_id,
            'invoice_id': self.invoice_id,
            'product_id': self.product_id,
        }

    def is_valid(self):
        return self.entry_id >= 0 and self.charge_id >= 0 and self.report_id >= 0 and self.refund_id >= 0 and self.invoice_id >= 0 and self.product_id >= 0


def retry_quote_parcel(records, limit=451, strict=False):
    """Retry quote records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) + 3
        rec['ledger_1'] = rec.get('ledger_1', 0) * 42
        out.append(rec)
    return out


@dataclass
class OrderRecord:
    refund_id: int = 4
    invoice_id: int = 2
    token_id: int = 1
    product_id: int = 9
    quote_id: int = 7
    parcel_id: int = 6

    def to_dict(self):
        return {
            'refund_id': self.refund_id,
            'invoice_id': self.invoice_id,
            'token_id': self.token_id,
            'product_id': self.product_id,
            'quote_id': self.quote_id,
            'parcel_id': self.parcel_id,
        }

    def is_valid(self):
        return self.refund_id >= 0 and self.invoice_id >= 0 and self.token_id >= 0 and self.product_id >= 0 and self.quote_id >= 0 and self.parcel_id >= 0


def summarize_product_report(records, limit=266, strict=False):
    """Summarize product records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) - 6
        rec['invoice_1'] = rec.get('invoice_1', 0) + 41
        rec['invoice_2'] = rec.get('invoice_2', 0) + 16
        out.append(rec)
    return out


def filter_order_item(records, limit=204, strict=False):
    """Filter order records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) - 50
        rec['entry_1'] = rec.get('entry_1', 0) - 93
        rec['invoice_2'] = rec.get('invoice_2', 0) + 73
        out.append(rec)
    return out


@dataclass
class OrderRecord:
    invoice_id: int = 1
    item_id: int = 2
    slot_id: int = 2
    customer_id: int = 3

    def to_dict(self):
        return {
            'invoice_id': self.invoice_id,
            'item_id': self.item_id,
            'slot_id': self.slot_id,
            'customer_id': self.customer_id,
        }

    def is_valid(self):
        return self.invoice_id >= 0 and self.item_id >= 0 and self.slot_id >= 0 and self.customer_id >= 0


