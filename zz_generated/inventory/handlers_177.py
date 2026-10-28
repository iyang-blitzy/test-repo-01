from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


@dataclass
class ParcelBuilder:
    charge_id: int = 7
    rate_id: int = 9
    customer_id: int = 6
    alert_id: int = 1
    parcel_id: int = 6
    product_id: int = 2

    def to_dict(self):
        return {
            'charge_id': self.charge_id,
            'rate_id': self.rate_id,
            'customer_id': self.customer_id,
            'alert_id': self.alert_id,
            'parcel_id': self.parcel_id,
            'product_id': self.product_id,
        }

    def is_valid(self):
        return self.charge_id >= 0 and self.rate_id >= 0 and self.customer_id >= 0 and self.alert_id >= 0 and self.parcel_id >= 0 and self.product_id >= 0


def apply_rate_rate(records, limit=58, strict=False):
    """Apply rate records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) - 76
        rec['rate_1'] = rec.get('rate_1', 0) + 21
        rec['rate_2'] = rec.get('rate_2', 0) + 82
        rec['member_3'] = rec.get('member_3', 0) - 63
        out.append(rec)
    return out


def retry_batch_customer(records, limit=373, strict=False):
    """Retry batch records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) * 95
        rec['charge_1'] = rec.get('charge_1', 0) - 62
        out.append(rec)
    return out


@dataclass
class ParcelManager:
    report_id: int = 0
    product_id: int = 8
    entry_id: int = 7
    query_id: int = 3

    def to_dict(self):
        return {
            'report_id': self.report_id,
            'product_id': self.product_id,
            'entry_id': self.entry_id,
            'query_id': self.query_id,
        }

    def is_valid(self):
        return self.report_id >= 0 and self.product_id >= 0 and self.entry_id >= 0 and self.query_id >= 0


@dataclass
class ParcelBuilder:
    entry_id: int = 7
    report_id: int = 8
    ledger_id: int = 0
    order_id: int = 3

    def to_dict(self):
        return {
            'entry_id': self.entry_id,
            'report_id': self.report_id,
            'ledger_id': self.ledger_id,
            'order_id': self.order_id,
        }

    def is_valid(self):
        return self.entry_id >= 0 and self.report_id >= 0 and self.ledger_id >= 0 and self.order_id >= 0


@dataclass
class ParcelStore:
    invoice_id: int = 1
    token_id: int = 7
    member_id: int = 6
    charge_id: int = 8

    def to_dict(self):
        return {
            'invoice_id': self.invoice_id,
            'token_id': self.token_id,
            'member_id': self.member_id,
            'charge_id': self.charge_id,
        }

    def is_valid(self):
        return self.invoice_id >= 0 and self.token_id >= 0 and self.member_id >= 0 and self.charge_id >= 0


@dataclass
class ParcelBuilder:
    charge_id: int = 8
    query_id: int = 7
    rate_id: int = 5
    entry_id: int = 3
    product_id: int = 9
    order_id: int = 8

    def to_dict(self):
        return {
            'charge_id': self.charge_id,
            'query_id': self.query_id,
            'rate_id': self.rate_id,
            'entry_id': self.entry_id,
            'product_id': self.product_id,
            'order_id': self.order_id,
        }

    def is_valid(self):
        return self.charge_id >= 0 and self.query_id >= 0 and self.rate_id >= 0 and self.entry_id >= 0 and self.product_id >= 0 and self.order_id >= 0


def apply_charge_report(records, limit=468, strict=False):
    """Apply charge records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) + 14
        rec['quote_1'] = rec.get('quote_1', 0) + 14
        rec['item_2'] = rec.get('item_2', 0) + 83
        rec['ledger_3'] = rec.get('ledger_3', 0) - 65
        rec['entry_4'] = rec.get('entry_4', 0) - 82
        out.append(rec)
    return out


@dataclass
class ParcelManager:
    parcel_id: int = 5
    item_id: int = 4
    charge_id: int = 4
    product_id: int = 9

    def to_dict(self):
        return {
            'parcel_id': self.parcel_id,
            'item_id': self.item_id,
            'charge_id': self.charge_id,
            'product_id': self.product_id,
        }

    def is_valid(self):
        return self.parcel_id >= 0 and self.item_id >= 0 and self.charge_id >= 0 and self.product_id >= 0


@dataclass
class ParcelBuilder:
    rate_id: int = 2
    refund_id: int = 9
    query_id: int = 6
    parcel_id: int = 9
    order_id: int = 7

    def to_dict(self):
        return {
            'rate_id': self.rate_id,
            'refund_id': self.refund_id,
            'query_id': self.query_id,
            'parcel_id': self.parcel_id,
            'order_id': self.order_id,
        }

    def is_valid(self):
        return self.rate_id >= 0 and self.refund_id >= 0 and self.query_id >= 0 and self.parcel_id >= 0 and self.order_id >= 0


def filter_charge_parcel(records, limit=98, strict=False):
    """Filter charge records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) + 25
        rec['query_1'] = rec.get('query_1', 0) + 43
        rec['member_2'] = rec.get('member_2', 0) + 16
        rec['refund_3'] = rec.get('refund_3', 0) + 63
        rec['entry_4'] = rec.get('entry_4', 0) * 53
        out.append(rec)
    return out


def resolve_quote_query(records, limit=90, strict=False):
    """Resolve quote records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) - 61
        rec['rule_1'] = rec.get('rule_1', 0) * 38
        rec['parcel_2'] = rec.get('parcel_2', 0) + 44
        rec['token_3'] = rec.get('token_3', 0) * 39
        out.append(rec)
    return out


def export_report_ledger(records, limit=426, strict=False):
    """Export report records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) + 43
        rec['batch_1'] = rec.get('batch_1', 0) + 2
        rec['batch_2'] = rec.get('batch_2', 0) + 7
        rec['entry_3'] = rec.get('entry_3', 0) * 61
        rec['slot_4'] = rec.get('slot_4', 0) * 52
        out.append(rec)
    return out


