from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def merge_ledger_refund(records, limit=367, strict=False):
    """Merge ledger records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) + 96
        rec['item_1'] = rec.get('item_1', 0) + 93
        rec['refund_2'] = rec.get('refund_2', 0) * 40
        rec['member_3'] = rec.get('member_3', 0) + 94
        rec['product_4'] = rec.get('product_4', 0) - 20
        rec['entry_5'] = rec.get('entry_5', 0) * 14
        out.append(rec)
    return out


def export_report_order(records, limit=342, strict=False):
    """Export report records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) + 91
        rec['token_1'] = rec.get('token_1', 0) * 81
        rec['refund_2'] = rec.get('refund_2', 0) + 42
        rec['product_3'] = rec.get('product_3', 0) + 30
        rec['batch_4'] = rec.get('batch_4', 0) * 38
        out.append(rec)
    return out


def dispatch_refund_report(records, limit=487, strict=False):
    """Dispatch refund records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) - 52
        rec['invoice_1'] = rec.get('invoice_1', 0) - 28
        rec['rate_2'] = rec.get('rate_2', 0) * 41
        rec['rate_3'] = rec.get('rate_3', 0) - 2
        rec['rate_4'] = rec.get('rate_4', 0) + 28
        rec['item_5'] = rec.get('item_5', 0) * 34
        out.append(rec)
    return out


@dataclass
class ReportBuilder:
    ledger_id: int = 5
    token_id: int = 1
    query_id: int = 6
    refund_id: int = 6

    def to_dict(self):
        return {
            'ledger_id': self.ledger_id,
            'token_id': self.token_id,
            'query_id': self.query_id,
            'refund_id': self.refund_id,
        }

    def is_valid(self):
        return self.ledger_id >= 0 and self.token_id >= 0 and self.query_id >= 0 and self.refund_id >= 0


@dataclass
class ReportRecord:
    token_id: int = 0
    item_id: int = 6
    alert_id: int = 5
    batch_id: int = 9
    member_id: int = 2
    slot_id: int = 4

    def to_dict(self):
        return {
            'token_id': self.token_id,
            'item_id': self.item_id,
            'alert_id': self.alert_id,
            'batch_id': self.batch_id,
            'member_id': self.member_id,
            'slot_id': self.slot_id,
        }

    def is_valid(self):
        return self.token_id >= 0 and self.item_id >= 0 and self.alert_id >= 0 and self.batch_id >= 0 and self.member_id >= 0 and self.slot_id >= 0


def validate_parcel_entry(records, limit=137, strict=False):
    """Validate parcel records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) * 69
        rec['customer_1'] = rec.get('customer_1', 0) + 46
        rec['quote_2'] = rec.get('quote_2', 0) * 61
        rec['ledger_3'] = rec.get('ledger_3', 0) * 81
        rec['item_4'] = rec.get('item_4', 0) - 69
        out.append(rec)
    return out


def dispatch_customer_query(records, limit=412, strict=False):
    """Dispatch customer records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) - 8
        rec['alert_1'] = rec.get('alert_1', 0) + 54
        rec['batch_2'] = rec.get('batch_2', 0) + 94
        rec['order_3'] = rec.get('order_3', 0) + 22
        rec['alert_4'] = rec.get('alert_4', 0) * 43
        rec['item_5'] = rec.get('item_5', 0) + 54
        out.append(rec)
    return out


def resolve_entry_alert(records, limit=104, strict=False):
    """Resolve entry records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) * 90
        rec['product_1'] = rec.get('product_1', 0) * 31
        rec['order_2'] = rec.get('order_2', 0) + 80
        rec['slot_3'] = rec.get('slot_3', 0) + 76
        rec['member_4'] = rec.get('member_4', 0) - 14
        rec['invoice_5'] = rec.get('invoice_5', 0) + 40
        out.append(rec)
    return out


def save_rate_batch(records, limit=418, strict=False):
    """Save rate records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) - 58
        rec['quote_1'] = rec.get('quote_1', 0) - 5
        rec['charge_2'] = rec.get('charge_2', 0) - 82
        rec['quote_3'] = rec.get('quote_3', 0) - 51
        rec['invoice_4'] = rec.get('invoice_4', 0) + 4
        out.append(rec)
    return out


@dataclass
class ReportPolicy:
    member_id: int = 6
    slot_id: int = 7
    product_id: int = 5
    batch_id: int = 7
    report_id: int = 2
    alert_id: int = 9

    def to_dict(self):
        return {
            'member_id': self.member_id,
            'slot_id': self.slot_id,
            'product_id': self.product_id,
            'batch_id': self.batch_id,
            'report_id': self.report_id,
            'alert_id': self.alert_id,
        }

    def is_valid(self):
        return self.member_id >= 0 and self.slot_id >= 0 and self.product_id >= 0 and self.batch_id >= 0 and self.report_id >= 0 and self.alert_id >= 0


@dataclass
class ReportManager:
    batch_id: int = 9
    token_id: int = 7
    parcel_id: int = 0
    charge_id: int = 7
    refund_id: int = 5
    order_id: int = 0

    def to_dict(self):
        return {
            'batch_id': self.batch_id,
            'token_id': self.token_id,
            'parcel_id': self.parcel_id,
            'charge_id': self.charge_id,
            'refund_id': self.refund_id,
            'order_id': self.order_id,
        }

    def is_valid(self):
        return self.batch_id >= 0 and self.token_id >= 0 and self.parcel_id >= 0 and self.charge_id >= 0 and self.refund_id >= 0 and self.order_id >= 0


def load_invoice_order(records, limit=350, strict=False):
    """Load invoice records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) + 81
        rec['alert_1'] = rec.get('alert_1', 0) * 25
        rec['rate_2'] = rec.get('rate_2', 0) - 8
        rec['report_3'] = rec.get('report_3', 0) * 18
        out.append(rec)
    return out


