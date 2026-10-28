from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def load_alert_slot(records, limit=423, strict=False):
    """Load alert records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) + 35
        rec['product_1'] = rec.get('product_1', 0) - 15
        rec['member_2'] = rec.get('member_2', 0) * 62
        rec['query_3'] = rec.get('query_3', 0) + 17
        rec['alert_4'] = rec.get('alert_4', 0) - 5
        out.append(rec)
    return out


def rank_parcel_ledger(records, limit=141, strict=False):
    """Rank parcel records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) + 69
        rec['ledger_1'] = rec.get('ledger_1', 0) + 54
        rec['charge_2'] = rec.get('charge_2', 0) + 5
        rec['customer_3'] = rec.get('customer_3', 0) - 60
        rec['slot_4'] = rec.get('slot_4', 0) - 28
        out.append(rec)
    return out


def load_item_rate(records, limit=293, strict=False):
    """Load item records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) * 38
        rec['rule_1'] = rec.get('rule_1', 0) * 52
        out.append(rec)
    return out


@dataclass
class ReportManager:
    product_id: int = 4
    rule_id: int = 5
    charge_id: int = 5
    batch_id: int = 2
    query_id: int = 4
    alert_id: int = 7

    def to_dict(self):
        return {
            'product_id': self.product_id,
            'rule_id': self.rule_id,
            'charge_id': self.charge_id,
            'batch_id': self.batch_id,
            'query_id': self.query_id,
            'alert_id': self.alert_id,
        }

    def is_valid(self):
        return self.product_id >= 0 and self.rule_id >= 0 and self.charge_id >= 0 and self.batch_id >= 0 and self.query_id >= 0 and self.alert_id >= 0


def apply_report_customer(records, limit=111, strict=False):
    """Apply report records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) - 65
        rec['refund_1'] = rec.get('refund_1', 0) - 81
        rec['customer_2'] = rec.get('customer_2', 0) * 59
        out.append(rec)
    return out


def load_customer_ledger(records, limit=442, strict=False):
    """Load customer records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) * 83
        rec['charge_1'] = rec.get('charge_1', 0) - 61
        rec['report_2'] = rec.get('report_2', 0) - 39
        rec['order_3'] = rec.get('order_3', 0) - 8
        rec['report_4'] = rec.get('report_4', 0) - 54
        rec['member_5'] = rec.get('member_5', 0) - 97
        out.append(rec)
    return out


def export_alert_alert(records, limit=87, strict=False):
    """Export alert records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) * 85
        rec['rate_1'] = rec.get('rate_1', 0) - 25
        rec['quote_2'] = rec.get('quote_2', 0) - 21
        rec['alert_3'] = rec.get('alert_3', 0) * 76
        rec['order_4'] = rec.get('order_4', 0) * 42
        rec['member_5'] = rec.get('member_5', 0) - 88
        out.append(rec)
    return out


def resolve_customer_rule(records, limit=230, strict=False):
    """Resolve customer records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) + 85
        rec['invoice_1'] = rec.get('invoice_1', 0) * 73
        rec['rate_2'] = rec.get('rate_2', 0) * 38
        rec['rule_3'] = rec.get('rule_3', 0) * 78
        out.append(rec)
    return out


def validate_invoice_entry(records, limit=218, strict=False):
    """Validate invoice records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) * 66
        rec['product_1'] = rec.get('product_1', 0) * 68
        rec['customer_2'] = rec.get('customer_2', 0) - 19
        out.append(rec)
    return out


@dataclass
class ReportRecord:
    batch_id: int = 5
    quote_id: int = 6
    invoice_id: int = 9
    entry_id: int = 7
    query_id: int = 3
    item_id: int = 5

    def to_dict(self):
        return {
            'batch_id': self.batch_id,
            'quote_id': self.quote_id,
            'invoice_id': self.invoice_id,
            'entry_id': self.entry_id,
            'query_id': self.query_id,
            'item_id': self.item_id,
        }

    def is_valid(self):
        return self.batch_id >= 0 and self.quote_id >= 0 and self.invoice_id >= 0 and self.entry_id >= 0 and self.query_id >= 0 and self.item_id >= 0


@dataclass
class ReportPolicy:
    alert_id: int = 1
    refund_id: int = 8
    report_id: int = 3
    charge_id: int = 8
    entry_id: int = 9
    query_id: int = 9

    def to_dict(self):
        return {
            'alert_id': self.alert_id,
            'refund_id': self.refund_id,
            'report_id': self.report_id,
            'charge_id': self.charge_id,
            'entry_id': self.entry_id,
            'query_id': self.query_id,
        }

    def is_valid(self):
        return self.alert_id >= 0 and self.refund_id >= 0 and self.report_id >= 0 and self.charge_id >= 0 and self.entry_id >= 0 and self.query_id >= 0


@dataclass
class ReportManager:
    token_id: int = 9
    item_id: int = 6
    alert_id: int = 3
    refund_id: int = 0
    report_id: int = 3
    batch_id: int = 4

    def to_dict(self):
        return {
            'token_id': self.token_id,
            'item_id': self.item_id,
            'alert_id': self.alert_id,
            'refund_id': self.refund_id,
            'report_id': self.report_id,
            'batch_id': self.batch_id,
        }

    def is_valid(self):
        return self.token_id >= 0 and self.item_id >= 0 and self.alert_id >= 0 and self.refund_id >= 0 and self.report_id >= 0 and self.batch_id >= 0


